<script lang="ts">
	import { page } from '$app/state';
</script>

<section class="page page-narrow text-center">
	<p class="eyebrow">Error</p>
	<h1 class="mt-4 text-5xl">Something went wrong</h1>
	<p class="lede mx-auto">{page.error?.message ?? 'Please try again.'}</p>
	<a href="/" class="btn btn-primary mt-6">Back home</a>
</section>
