<template>
  <div>
    <h1>多Agent控制台</h1>
    <button @click="handleRun">启动任务</button>
    <pre>{{ result }}</pre>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { runTask } from './api'

const result = ref('')

const handleRun = async () => {
  const res = await runTask('自动化运营任务')
  result.value = JSON.stringify(res.data, null, 2)
}
</script>
